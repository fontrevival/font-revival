# MacKellar Pictorial Initials 1878

Forty engraved initials with objects, figures, plants and architecture. Two are corners from which branches spread along the head and down the left side of the page.

![Historical scan beside the vector revival](specimens/preview.png)

**40 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarPictorialInitials1878-Regular.otf) · [TTF](fonts/MacKellarPictorialInitials1878-Regular.ttf) · [WOFF2](web/MacKellarPictorialInitials1878-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-pictorial-initials-1878-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/mackellar-pictorial-initials-1878/svg/multitone/mackellar-1878-series-2-initial-a.svg"
     alt="Weapons and armour initial A" height="96">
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
    width: 0.889333em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Weapons and armour initial A">
  <use href="collection/mackellar-pictorial-initials-1878/web/icons-multitone.svg#mackellar-1878-series-2-initial-a"></use>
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
<link rel="stylesheet" href="collection/mackellar-pictorial-initials-1878/web/icons.css">
<span class="fr-icon fr-mackellar-1878-series-2-initial-a" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Weapons and armour initial A</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
170 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan

**Designer:** Historical engravers uncredited

**Observed:** Pages 743 to 745 show individual letters from thirteen series. The Fourth Series places G and H in gateways. The Ninth and Tenth each show a single corner. The two examples of the Eleventh Series frame church façades.

**Interpreted or new:** The outlines combine the two impressions. Fine strokes that run together are interpreted at the scale of the printed letters. The spacing around each initial is independent of the plate layout.

- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n825, printed page 743](https://archive.org/details/cu31924032183760/page/n825/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n827, printed page 744](https://archive.org/details/cu31924032183760/page/n827/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n829, printed page 745](https://archive.org/details/cu31924032183760/page/n829/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n645, printed page 743](https://archive.org/details/eleventhbookofsp00mack/page/n645/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n647, printed page 744](https://archive.org/details/eleventhbookofsp00mack/page/n647/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n649, printed page 745](https://archive.org/details/eleventhbookofsp00mack/page/n649/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-pictorial-initials-1878
python scripts/fontrevival.py sizecheck mackellar-pictorial-initials-1878
python scripts/fontrevival.py check mackellar-pictorial-initials-1878
python scripts/fontrevival.py glyph mackellar-pictorial-initials-1878 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.

## Detailed icon fonts

The densest engravings use default OpenType `ccmp` shaping to assemble registered outline pieces. Each icon keeps one character code and its original advance width. This retains fine engraved detail while keeping each piece within renderer limits. Keep OpenType shaping enabled. Software that draws glyphs without shaping uses a simplified compatibility outline; use the SVG for full detail in those applications. The source manifest records each piece and the canonical drawing it belongs to.
