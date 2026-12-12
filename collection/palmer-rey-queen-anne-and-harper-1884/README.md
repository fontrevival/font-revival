# Palmer and Rey Queen Anne and Harper 1884

Three treatments of the Queen-Anne Text capitals and seven separately priced Harper rimmed initials.

![Historical scan beside the vector revival](specimens/preview.png)

**30 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/PalmerandReyQueenAnneandHarper1884-Regular.otf) · [TTF](fonts/PalmerandReyQueenAnneandHarper1884-Regular.ttf) · [WOFF2](web/PalmerandReyQueenAnneandHarper1884-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/palmer-rey-queen-anne-and-harper-1884-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/palmer-rey-queen-anne-and-harper-1884/svg/palmer-rey-1884-n123-queen-anne-black-b.svg"
     alt="Queen-Anne black initial B" height="96">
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
    width: 0.495000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Queen-Anne black initial B">
  <use href="collection/palmer-rey-queen-anne-and-harper-1884/web/icons.svg#palmer-rey-1884-n123-queen-anne-black-b"></use>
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
<link rel="stylesheet" href="collection/palmer-rey-queen-anne-and-harper-1884/web/icons.css">
<span class="fr-icon fr-palmer-rey-1884-n123-queen-anne-black-b" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Queen-Anne black initial B</span>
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

**Foundry:** Palmer & Rey

**Designer:** Historical engravers uncredited

**Observed:** Queen-Anne Text on page 123 compares black, shaded and open capitals. The M appears in each style at two sizes. The title supplies the larger hatched A, Q and T. The corresponding 1887 leaf has the same settings. The Harper specimens on page 132 show a fine rim outside the main stroke of selected capitals.

**Interpreted or new:** The letters are individual images. The plain Harper letters and the common lowercase of Queen-Anne Text remain in the source pages. All outlines follow the surviving impressions.

- [Palmer & Rey, New Specimen Book, 1884, archive leaf n123](https://archive.org/details/newspecimenbook00palmrich/page/n123/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n132](https://archive.org/details/newspecimenbook00palmrich/page/n132/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n146](https://archive.org/details/thirdrevisedspec00palmrich/page/n146/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build palmer-rey-queen-anne-and-harper-1884
python scripts/fontrevival.py sizecheck palmer-rey-queen-anne-and-harper-1884
python scripts/fontrevival.py check palmer-rey-queen-anne-and-harper-1884
python scripts/fontrevival.py glyph palmer-rey-queen-anne-and-harper-1884 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
