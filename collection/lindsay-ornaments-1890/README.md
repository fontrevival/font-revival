# Lindsay Ornaments 1890

Border sorts, a weather signal, ornamental corners and a blind-stamped ivy corner from the Lindsay Type Foundry specimen.

![Historical scan beside the vector revival](specimens/preview.png)

**32 icon(s) · Version 1.003 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/LindsayOrnaments1890-Regular.otf) · [TTF](fonts/LindsayOrnaments1890-Regular.ttf) · [WOFF2](web/LindsayOrnaments1890-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/lindsay-ornaments-1890-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/lindsay-ornaments-1890/svg/lindsay-1890-leaf201-weather-flag-2.svg"
     alt="Blue rain-or-snow signal flag" height="96">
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
    width: 0.749512em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Blue rain-or-snow signal flag">
  <use href="collection/lindsay-ornaments-1890/web/icons.svg#lindsay-1890-leaf201-weather-flag-2"></use>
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
<link rel="stylesheet" href="collection/lindsay-ornaments-1890/web/icons.css">
<span class="fr-icon fr-lindsay-1890-leaf201-weather-flag-2" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Blue rain-or-snow signal flag</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
64 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Lindsay Type Foundry

**Designer:** Lindsay Type Foundry

**Observed:** Thirty-one independent designs from unnumbered PDF pages 201, 203 and 205, and a foliate die repeated at the corners of both boards. Nonpareil Border No. 2 appears as two loose sorts and as a complete frame.

**Interpreted or new:** Small ink voids in the blue weather signal are cleared. The border components use individually proofed thresholds to preserve curled stems, rings and open areas. The repeat and corner of Nonpareil No. 2 use measured petal centres and rail curves. Their fine tips and joins are regularised interpretations of the surviving ink. The relief of the ribbon, fine branch lines, arch and flower shading are redrawn from the isolated pieces and their repeats. Paired curves and the intervals of short shade marks are regularised.

- [Lindsay Type Foundry specimen (1890), Border Ornaments No. 1 and Signal Service Signs, unnumbered PDF p. 201](https://archive.org/details/specimenofprinti00lind/page/n201/mode/1up) — 1890 United States publication, public domain by age. Original native Library of Congress scan in the Internet Archive. [Rights basis](https://archive.org/metadata/specimenofprinti00lind).
- [Lindsay Type Foundry specimen (1890), Agate, Nonpareil, Long Primer and Pica borders, unnumbered PDF p. 203](https://archive.org/details/specimenofprinti00lind/page/n203/mode/1up) — 1890 United States publication, public domain by age. Original native Library of Congress scan in the Internet Archive. [Rights basis](https://archive.org/metadata/specimenofprinti00lind).
- [Lindsay Type Foundry specimen (1890), Rustic corners, ornamental dashes and ornamental corners, unnumbered PDF p. 205](https://archive.org/details/specimenofprinti00lind/page/n205/mode/1up) — 1890 United States publication, public domain by age. Original native Library of Congress scan in the Internet Archive. [Rights basis](https://archive.org/metadata/specimenofprinti00lind).
- [Lindsay 1890, front cloth cover, archive leaf 1, PDF p. 1](https://archive.org/details/specimenofprinti00lind/page/n1/mode/1up) — 1890 United States publication in the public domain by age. [Rights basis](https://archive.org/metadata/specimenofprinti00lind).
- [Lindsay 1890, rear cloth cover, archive leaf 212, PDF p. 212](https://archive.org/details/specimenofprinti00lind/page/n212/mode/1up) — 1890 United States publication in the public domain by age. [Rights basis](https://archive.org/metadata/specimenofprinti00lind).
- [Pacific Coast Blue Book, 1896, p. 146](https://archive.org/details/pacificcoastblue00amerrich/page/n150/mode/1up) — Original United States printing published in 1896, public domain. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build lindsay-ornaments-1890
python scripts/fontrevival.py sizecheck lindsay-ornaments-1890
python scripts/fontrevival.py check lindsay-ornaments-1890
python scripts/fontrevival.py glyph lindsay-ornaments-1890 uniE000
```
