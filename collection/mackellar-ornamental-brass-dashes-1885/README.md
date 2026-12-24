# MacKellar Ornamental Brass Dashes 1885

Engraved ornamental dashes with shaded beads, interlaced loops, undulating rules and foliate centres.

![Historical scan beside the vector revival](specimens/preview.png)

**33 icon(s) · Version 1.002 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarOrnamentalBrassDashes1885-Regular.otf) · [TTF](fonts/MacKellarOrnamentalBrassDashes1885-Regular.ttf) · [WOFF2](web/MacKellarOrnamentalBrassDashes1885-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-ornamental-brass-dashes-1885-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/mackellar-ornamental-brass-dashes-1885/svg/mackellar-1885-p34-ornamental-dash-1.svg"
     alt="Open diamond on straight tapered arms" height="96">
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
    width: 1.910000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Open diamond on straight tapered arms">
  <use href="collection/mackellar-ornamental-brass-dashes-1885/web/icons.svg#mackellar-1885-p34-ornamental-dash-1"></use>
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
<link rel="stylesheet" href="collection/mackellar-ornamental-brass-dashes-1885/web/icons.css">
<span class="fr-icon fr-mackellar-1885-p34-ornamental-dash-1" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Open diamond on straight tapered arms</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
120 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Designer:** Historical brass engravers uncredited

**Observed:** The 1878 and 1885 settings carry forty-five numbered dashes around a diamond of graded brass braces. The 1892 plate repeats thirty-two of those numbers.

**Interpreted or new:** The selected complete impressions are rotated to read horizontally and squared to the original terminal axis. Local paper and ink levels preserve fine curls and counters. The fitted outlines restore continuous strokes and open counters, using repeated curves for indistinct shading. In No. 16 the clearer right spear determines the spacing of the left hatching. Eighteen further dashes follow the 1876 Handy Book. Paired pen strokes restore fine loops, shaded spearheads and lighter hatching.

- [MacKellar, Smiths & Jordan, 1878, Brass Braces and Ornamental Dashes, p. 34](https://archive.org/details/eleventhbookofsp00mack/page/n33/mode/1up) — Original United States printing, public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, 1885, Brass Braces and Ornamental Dashes, p. 34](https://archive.org/details/cu31924032183760/page/n39/mode/1up) — Original United States printing, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, 1892, Brass Braces and Ornamental Dashes, p. 21](https://archive.org/details/specimensofprint00mackrich/page/n23/mode/1up) — Original United States printing, public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
- [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n23, printed page 21](https://archive.org/details/printershandyboo00mack/page/n23/mode/1up) — United States printing of 1876. Public domain by age. Library of Congress copy. [Rights basis](https://archive.org/details/printershandyboo00mack).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-ornamental-brass-dashes-1885
python scripts/fontrevival.py sizecheck mackellar-ornamental-brass-dashes-1885
python scripts/fontrevival.py check mackellar-ornamental-brass-dashes-1885
python scripts/fontrevival.py glyph mackellar-ornamental-brass-dashes-1885 uniE000
```
