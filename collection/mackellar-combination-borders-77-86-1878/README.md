# MacKellar Combination Borders 77-86 1878

Numbered ornamental medallions, chromatic stock, drapery, rope, meander and elliptical border castings.

![Historical scan beside the vector revival](specimens/preview.png)

**101 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarCombinationBorders77to861878-Regular.otf) · [TTF](fonts/MacKellarCombinationBorders77to861878-Regular.ttf) · [WOFF2](web/MacKellarCombinationBorders77to861878-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-combination-borders-77-86-1878-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/mackellar-combination-borders-77-86-1878/svg/mackellar-1878-border-77-no-1.svg"
     alt="Engraved parallel border tile with outward flower buds" height="96">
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
    width: 0.478516em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Engraved parallel border tile with outward flower buds">
  <use href="collection/mackellar-combination-borders-77-86-1878/web/icons.svg#mackellar-1878-border-77-no-1"></use>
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
<link rel="stylesheet" href="collection/mackellar-combination-borders-77-86-1878/web/icons.css">
<span class="fr-icon fr-mackellar-1878-border-77-no-1" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Engraved parallel border tile with outward flower buds</span>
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

**Observed:** Matched original numbered charts on pp. 651–655 of the 1878 and 1885 Eleventh Book of Specimens. The stock inventory records duplicate orientations, casting sizes and chromatic roles.

**Interpreted or new:** The clearest native outlines preserve the engraved detail. The inventory cross-references related dimensions, reflections and prior stock. The revised strokes in rope-border.json follow the MacKellar impressions and the 1890 Chicago setting. Thin engraved lines and intervals are restored from the clearer repetitions.

- [MacKellar, Smiths & Jordan, 1878, p. 651, numbered combination borders.](https://archive.org/details/eleventhbookofsp00mack/page/n607/mode/1up) — United States original published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, 1885, p. 651, numbered combination borders.](https://archive.org/details/cu31924032183760/page/n757/mode/1up) — United States original published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, 1878, p. 652, numbered combination borders.](https://archive.org/details/eleventhbookofsp00mack/page/n609/mode/1up) — United States original published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, 1885, p. 652, numbered combination borders.](https://archive.org/details/cu31924032183760/page/n759/mode/1up) — United States original published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, 1878, p. 653, numbered combination borders.](https://archive.org/details/eleventhbookofsp00mack/page/n611/mode/1up) — United States original published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, 1885, p. 653, numbered combination borders.](https://archive.org/details/cu31924032183760/page/n761/mode/1up) — United States original published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, 1878, p. 654, numbered combination borders.](https://archive.org/details/eleventhbookofsp00mack/page/n613/mode/1up) — United States original published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, 1885, p. 654, numbered combination borders.](https://archive.org/details/cu31924032183760/page/n763/mode/1up) — United States original published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, 1878, p. 655, numbered combination borders.](https://archive.org/details/eleventhbookofsp00mack/page/n615/mode/1up) — United States original published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, 1885, p. 655, numbered combination borders.](https://archive.org/details/cu31924032183760/page/n765/mode/1up) — United States original published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 461, printed page 451.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=461) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-combination-borders-77-86-1878
python scripts/fontrevival.py sizecheck mackellar-combination-borders-77-86-1878
python scripts/fontrevival.py check mackellar-combination-borders-77-86-1878
python scripts/fontrevival.py glyph mackellar-combination-borders-77-86-1878 uniE001
```
