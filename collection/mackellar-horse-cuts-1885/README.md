# MacKellar Horse Cuts 1885

Numbered engravings of horses and mules, including harnessed teams and handlers.

![Historical scan beside the vector revival](specimens/preview.png)

**11 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarHorseCuts1885-Regular.otf) · [TTF](fonts/MacKellarHorseCuts1885-Regular.ttf) · [WOFF2](web/MacKellarHorseCuts1885-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-horse-cuts-1885-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/mackellar-horse-cuts-1885/svg/multitone/mackellar-1885-p912-horse-cut-2893.svg"
     alt="Mule with handler and a horse looking over the fence" height="96">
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
    width: 1.388000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Mule with handler and a horse looking over the fence">
  <use href="collection/mackellar-horse-cuts-1885/web/icons-multitone.svg#mackellar-1885-p912-horse-cut-2893"></use>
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
<link rel="stylesheet" href="collection/mackellar-horse-cuts-1885/web/icons.css">
<span class="fr-icon fr-mackellar-1885-p912-horse-cut-2893" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Mule with handler and a horse looking over the fence</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
184 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan

**Designer:** Historical engravers uncredited

**Observed:** Both original catalogues print the separately sold engravings.

**Interpreted or new:** The 1878 impressions preserve finer engraving. The 1885 catalogue gives a second view of each numbered design.

- [MacKellar, Smiths & Jordan, Horse and Mule Engravings, 1878, printed p. 912](https://archive.org/details/eleventhbookofsp00mack/page/n827/mode/1up) — Original United States printing, published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, Horse and Mule Engravings, 1885, printed p. 912](https://archive.org/details/cu31924032183760/page/n1013/mode/1up) — Original United States printing, published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, Horse and Mule Engravings, 1878, printed p. 913](https://archive.org/details/eleventhbookofsp00mack/page/n829/mode/1up) — Original United States printing, published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, Horse and Mule Engravings, 1885, printed p. 913](https://archive.org/details/cu31924032183760/page/n1015/mode/1up) — Original United States printing, published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, Horse and Mule Engravings, 1878, printed p. 914](https://archive.org/details/eleventhbookofsp00mack/page/n831/mode/1up) — Original United States printing, published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, Horse and Mule Engravings, 1885, printed p. 914](https://archive.org/details/cu31924032183760/page/n1017/mode/1up) — Original United States printing, published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, Horse and Mule Engravings, 1878, printed p. 915](https://archive.org/details/eleventhbookofsp00mack/page/n833/mode/1up) — Original United States printing, published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, Horse and Mule Engravings, 1885, printed p. 915](https://archive.org/details/cu31924032183760/page/n1019/mode/1up) — Original United States printing, published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, Horse and Mule Engravings, 1878, printed p. 916](https://archive.org/details/eleventhbookofsp00mack/page/n835/mode/1up) — Original United States printing, published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, Horse and Mule Engravings, 1885, printed p. 916](https://archive.org/details/cu31924032183760/page/n1021/mode/1up) — Original United States printing, published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, Horse and Mule Engravings, 1878, printed p. 918](https://archive.org/details/eleventhbookofsp00mack/page/n839/mode/1up) — Original United States printing, published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, Horse and Mule Engravings, 1885, printed p. 918](https://archive.org/details/cu31924032183760/page/n1025/mode/1up) — Original United States printing, published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, Horse and Mule Engravings, 1878, printed p. 919](https://archive.org/details/eleventhbookofsp00mack/page/n841/mode/1up) — Original United States printing, published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, Horse and Mule Engravings, 1885, printed p. 919](https://archive.org/details/cu31924032183760/page/n1027/mode/1up) — Original United States printing, published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 253](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=253) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 255](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=255) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-horse-cuts-1885
python scripts/fontrevival.py sizecheck mackellar-horse-cuts-1885
python scripts/fontrevival.py check mackellar-horse-cuts-1885
python scripts/fontrevival.py glyph mackellar-horse-cuts-1885 uniE000
```

## Detailed icon fonts

The densest engravings use default OpenType `ccmp` shaping to assemble registered outline pieces. Each icon keeps one character code and its original advance width. This retains fine engraved detail while keeping each piece within renderer limits. Keep OpenType shaping enabled. Software that draws glyphs without shaping uses a simplified compatibility outline; use the SVG for full detail in those applications. The source manifest records each piece and the canonical drawing it belongs to.
