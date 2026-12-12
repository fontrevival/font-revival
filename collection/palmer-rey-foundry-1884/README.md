# Palmer and Rey Foundry 1884

D. Van Vleck’s engraved street view of Palmer & Rey’s San Francisco offices. A pair of horses draws a delivery wagon past the cast-iron arcade.

![Historical scan beside the vector revival](specimens/preview.png)

**1 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/PalmerandReyFoundry1884-Regular.otf) · [TTF](fonts/PalmerandReyFoundry1884-Regular.ttf) · [WOFF2](web/PalmerandReyFoundry1884-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/palmer-rey-foundry-1884-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/palmer-rey-foundry-1884/svg/multitone/palmer-rey-1884-n6-premises.svg"
     alt="Palmer &amp; Rey’s premises with two horse-drawn wagons" height="96">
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
    width: 0.591000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Palmer &amp; Rey’s premises with two horse-drawn wagons">
  <use href="collection/palmer-rey-foundry-1884/web/icons-multitone.svg#palmer-rey-1884-n6-premises"></use>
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
<link rel="stylesheet" href="collection/palmer-rey-foundry-1884/web/icons.css">
<span class="fr-icon fr-palmer-rey-1884-n6-premises" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Palmer &amp; Rey’s premises with two horse-drawn wagons</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
320 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Palmer & Rey

**Designer:** D. Van Vleck

**Observed:** Window shading, reflections and letters cut into dark signs identify the glazing and the different businesses in the building. The engraver signed the pavement at the lower right.

**Interpreted or new:** Small marks in the surrounding paper are excluded. The perspective view, lettering and signature follow the original engraving. The plate is intended for large display.

- [Palmer & Rey, New Specimen Book, 1884, archive leaf n6](https://archive.org/details/newspecimenbook00palmrich/page/n6/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n10](https://archive.org/details/thirdrevisedspec00palmrich/page/n10/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Fifth Revised Specimen Book, 1892, frontispiece, PDF page 10](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/palmer-rey/palmer-rey-1892-google-stanford--Specimen_Book_and_Price_List_of_Printing--also-illus-equipment-ads.pdf#page=10) — Published in the United States in 1892. Public domain. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/palmer-rey/palmer-rey-1892-google-stanford--Specimen_Book_and_Price_List_of_Printing--also-illus-equipment-ads.pdf).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build palmer-rey-foundry-1884
python scripts/fontrevival.py sizecheck palmer-rey-foundry-1884
python scripts/fontrevival.py check palmer-rey-foundry-1884
python scripts/fontrevival.py glyph palmer-rey-foundry-1884 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.

## Detailed icon fonts

The densest engravings use default OpenType `ccmp` shaping to assemble registered outline pieces. Each icon keeps one character code and its original advance width. This retains fine engraved detail while keeping each piece within renderer limits. Keep OpenType shaping enabled. Software that draws glyphs without shaping uses a simplified compatibility outline; use the SVG for full detail in those applications. The source manifest records each piece and the canonical drawing it belongs to.
