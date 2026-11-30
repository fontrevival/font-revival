# Barnhart Pony Decorative Plates 1893

A branch-house engraving and three engraved stock-mark states from the Pony specimen.

![Historical scan beside the vector revival](specimens/preview.png)

**4 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/BarnhartPonyPlates1893-Regular.otf) · [TTF](fonts/BarnhartPonyPlates1893-Regular.ttf) · [WOFF2](web/BarnhartPonyPlates1893-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/barnhart-pony-plates-1893-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/barnhart-pony-plates-1893/svg/multitone/bbs-pony-1893-branch-houses.svg"
     alt="Manz &amp; Co. engraving of five branch houses" height="96">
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
    width: 0.620117em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Manz &amp; Co. engraving of five branch houses">
  <use href="collection/barnhart-pony-plates-1893/web/icons-multitone.svg#bbs-pony-1893-branch-houses"></use>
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
<link rel="stylesheet" href="collection/barnhart-pony-plates-1893/web/icons.css">
<span class="fr-icon fr-bbs-pony-1893-branch-houses" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Manz &amp; Co. engraving of five branch houses</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
512 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Barnhart Brothers & Spindler, Chicago

**Designer:** Manz & Co. signed the branch-house engraving

**Observed:** The complete signed composition and repeated Great Western Type Foundry trade device are traced from the public-domain Pony specimen image sequence.

**Interpreted or new:** Three modern ink tones retain shaded linework. A measured global deskew levels the branch-house plate. The recurrent device keeps its three historically printed ribbon states.

- [Pony Specimen Book and Price List (1893–4), Reader folio 2, unnumbered Main and Associate Houses plate](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA2&focus=viewport) — 1893–1894 United States publication in the public domain. The unchanged high-detail Google Books reader image is retained. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List (1893–4), Printed p. 60, Unlettered upper ribbon](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA60&focus=viewport) — 1893–1894 United States publication in the public domain. The unchanged high-detail Google Books reader image is retained. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List (1893–4), Printed p. 49, Patented stock mark](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA49&focus=viewport) — 1893–1894 United States publication in the public domain. The unchanged high-detail Google Books reader image is retained. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List (1893–4), Printed p. 196, Patent Applied For stock mark](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA196&focus=viewport) — 1893–1894 United States publication in the public domain. The unchanged high-detail Google Books reader image is retained. [Rights basis](https://catalog.hathitrust.org/Record/008609009).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build barnhart-pony-plates-1893
python scripts/fontrevival.py sizecheck barnhart-pony-plates-1893
python scripts/fontrevival.py check barnhart-pony-plates-1893
python scripts/fontrevival.py glyph barnhart-pony-plates-1893 uniE000
```

## Detailed icon fonts

The densest engravings use default OpenType `ccmp` shaping to assemble registered outline pieces. Each icon keeps one character code and its original advance width. This retains fine engraved detail while keeping each piece within renderer limits. Keep OpenType shaping enabled. Software that draws glyphs without shaping uses a simplified compatibility outline; use the SVG for full detail in those applications. The source manifest records each piece and the canonical drawing it belongs to.
