# Cincinnati Newspaper Headings and Cuts 1870

Twelve lettered ribbons and small newspaper illustrations of dress, transport, trades, animals and household goods.

![Historical scan beside the vector revival](specimens/preview.png)

**35 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/CincinnatiNewspaperHeadingsandCuts1870-Regular.otf) · [TTF](fonts/CincinnatiNewspaperHeadingsandCuts1870-Regular.ttf) · [WOFF2](web/CincinnatiNewspaperHeadingsandCuts1870-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/cincinnati-newspaper-headings-and-cuts-1870-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/cincinnati-newspaper-headings-and-cuts-1870/svg/cincinnati-1870-p221-cut-4197.svg"
     alt="Hardware on a folded ribbon" height="96">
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
<svg class="revival-cut" role="img" aria-label="Hardware on a folded ribbon">
  <use href="collection/cincinnati-newspaper-headings-and-cuts-1870/web/icons.svg#cincinnati-1870-p221-cut-4197"></use>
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
<link rel="stylesheet" href="collection/cincinnati-newspaper-headings-and-cuts-1870/web/icons.css">
<span class="fr-icon fr-cincinnati-1870-p221-cut-4197" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Hardware on a folded ribbon</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
138 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Cincinnati Type Foundry

**Designer:** Historical engravers uncredited

**Observed:** The Cincinnati Type Foundry sold the series by number and price letter. Several drawings recur in later trade and subject groups.

**Interpreted or new:** Contours follow the printed ink. The tracing record identifies the crop and any cleaning or rotation for each design.

- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 221](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=221) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, printed p. 45, PDF page 269](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=269) — United States edition published in Cincinnati in 1888. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, printed p. 61, PDF page 285](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=285) — United States edition published in Cincinnati in 1888. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, printed p. 64, PDF page 288](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=288) — United States edition published in Cincinnati in 1888. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, printed p. 69, PDF page 293](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=293) — United States edition published in Cincinnati in 1888. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, printed p. 72, PDF page 296](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=296) — United States edition published in Cincinnati in 1888. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, printed p. 73, PDF page 297](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=297) — United States edition published in Cincinnati in 1888. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, Google Books PDF page 222](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/cincinnati/cincinnati-1870-google-nypl--The_Cincinnati_Type_Foundry_Co_s_specime.pdf) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n139](https://archive.org/details/fifteenthbookofs00cincrich/page/n139/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n160](https://archive.org/details/fifteenthbookofs00cincrich/page/n160/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n161](https://archive.org/details/fifteenthbookofs00cincrich/page/n161/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n164](https://archive.org/details/fifteenthbookofs00cincrich/page/n164/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build cincinnati-newspaper-headings-and-cuts-1870
python scripts/fontrevival.py sizecheck cincinnati-newspaper-headings-and-cuts-1870
python scripts/fontrevival.py check cincinnati-newspaper-headings-and-cuts-1870
python scripts/fontrevival.py glyph cincinnati-newspaper-headings-and-cuts-1870 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
