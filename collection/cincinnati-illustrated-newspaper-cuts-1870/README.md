# Cincinnati Illustrated Newspaper Cuts 1870

Engravings for newspaper notices, including railway trains, trades, animals, portraits and household goods.

![Historical scan beside the vector revival](specimens/preview.png)

**30 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/CincinnatiIllustratedNewspaperCuts1870-Regular.otf) · [TTF](fonts/CincinnatiIllustratedNewspaperCuts1870-Regular.ttf) · [WOFF2](web/CincinnatiIllustratedNewspaperCuts1870-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/cincinnati-illustrated-newspaper-cuts-1870-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/cincinnati-illustrated-newspaper-cuts-1870/svg/multitone/cincinnati-1870-p223-cut-4324.svg"
     alt="Artist’s oval palette with dark dabs of paint and four brushes" height="96">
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
<svg class="revival-cut" role="img" aria-label="Artist’s oval palette with dark dabs of paint and four brushes">
  <use href="collection/cincinnati-illustrated-newspaper-cuts-1870/web/icons-multitone.svg#cincinnati-1870-p223-cut-4324"></use>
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
<link rel="stylesheet" href="collection/cincinnati-illustrated-newspaper-cuts-1870/web/icons.css">
<span class="fr-icon fr-cincinnati-1870-p223-cut-4324" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Artist’s oval palette with dark dabs of paint and four brushes</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
148 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Cincinnati Type Foundry

**Designer:** Historical engravers uncredited

**Observed:** The 1870 sheet is numbered 4314 to 4398. The foundry subsequently grouped many of the subjects by trade.

**Interpreted or new:** Contours follow the printed ink. The tracing record identifies the crop and any cleaning or rotation for each design.

- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 223](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=223) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, printed p. 35, PDF page 259](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=259) — United States edition published in Cincinnati in 1888. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, printed p. 46, PDF page 270](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=270) — United States edition published in Cincinnati in 1888. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, printed p. 59, PDF page 283](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=283) — United States edition published in Cincinnati in 1888. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n139](https://archive.org/details/fifteenthbookofs00cincrich/page/n139/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n146](https://archive.org/details/fifteenthbookofs00cincrich/page/n146/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n157](https://archive.org/details/fifteenthbookofs00cincrich/page/n157/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n158](https://archive.org/details/fifteenthbookofs00cincrich/page/n158/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n162](https://archive.org/details/fifteenthbookofs00cincrich/page/n162/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n164](https://archive.org/details/fifteenthbookofs00cincrich/page/n164/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n165](https://archive.org/details/fifteenthbookofs00cincrich/page/n165/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n169](https://archive.org/details/fifteenthbookofs00cincrich/page/n169/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n171](https://archive.org/details/fifteenthbookofs00cincrich/page/n171/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n172](https://archive.org/details/fifteenthbookofs00cincrich/page/n172/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n173](https://archive.org/details/fifteenthbookofs00cincrich/page/n173/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n174](https://archive.org/details/fifteenthbookofs00cincrich/page/n174/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n175](https://archive.org/details/fifteenthbookofs00cincrich/page/n175/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n177](https://archive.org/details/fifteenthbookofs00cincrich/page/n177/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build cincinnati-illustrated-newspaper-cuts-1870
python scripts/fontrevival.py sizecheck cincinnati-illustrated-newspaper-cuts-1870
python scripts/fontrevival.py check cincinnati-illustrated-newspaper-cuts-1870
python scripts/fontrevival.py glyph cincinnati-illustrated-newspaper-cuts-1870 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
