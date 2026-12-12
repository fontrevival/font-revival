# Palmer and Rey Wood Type Borders 1884

Twenty corners and twenty-five repeating units from the wood type section.

![Historical scan beside the vector revival](specimens/preview.png)

**45 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/PalmerandReyWoodTypeBorders1884-Regular.otf) · [TTF](fonts/PalmerandReyWoodTypeBorders1884-Regular.ttf) · [WOFF2](web/PalmerandReyWoodTypeBorders1884-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/palmer-rey-wood-type-borders-1884-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/palmer-rey-wood-type-borders-1884/svg/palmer-rey-1884-n145-wood-border-145.svg"
     alt="Ring in a concave diamond" height="96">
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
    width: 0.683500em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Ring in a concave diamond">
  <use href="collection/palmer-rey-wood-type-borders-1884/web/icons.svg#palmer-rey-1884-n145-wood-border-145"></use>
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
<link rel="stylesheet" href="collection/palmer-rey-wood-type-borders-1884/web/icons.css">
<span class="fr-icon fr-palmer-rey-1884-n145-wood-border-145" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Ring in a concave diamond</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
72 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Palmer & Rey

**Designer:** William H. Page Wood Type Company

**Observed:** The sheets name the Wm. H. Page Wood Type Co. of Norwich, Connecticut, as manufacturer and Palmer & Rey of San Francisco as agents. Each of twenty settings has its own border. A separate sheet also gives six straight patterns. The Greek key of Border No. 276 runs in the opposite direction to Wood Border No. 110 in the 1893 Pony specimen. The eight-petal corner is a separate block.

**Interpreted or new:** Fit straight lines locally on the upright leaf. Turn the selected side to the top or the selected corner to the upper left. The four measured points in the tracing recipe bound the chosen interval after this turn. Sample each quadrilateral at its measured size to remove scan inclination and exclude neighbouring pieces. Leave the diagonal seams visible at the corners.

- [Palmer & Rey, New Specimen Book, 1884, archive leaf n145](https://archive.org/details/newspecimenbook00palmrich/page/n145/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n146](https://archive.org/details/newspecimenbook00palmrich/page/n146/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n147](https://archive.org/details/newspecimenbook00palmrich/page/n147/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n148](https://archive.org/details/newspecimenbook00palmrich/page/n148/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n149](https://archive.org/details/newspecimenbook00palmrich/page/n149/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n150](https://archive.org/details/newspecimenbook00palmrich/page/n150/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n151](https://archive.org/details/newspecimenbook00palmrich/page/n151/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n152](https://archive.org/details/newspecimenbook00palmrich/page/n152/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n153](https://archive.org/details/newspecimenbook00palmrich/page/n153/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n154](https://archive.org/details/newspecimenbook00palmrich/page/n154/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n155](https://archive.org/details/newspecimenbook00palmrich/page/n155/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n156](https://archive.org/details/newspecimenbook00palmrich/page/n156/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n157](https://archive.org/details/newspecimenbook00palmrich/page/n157/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n158](https://archive.org/details/newspecimenbook00palmrich/page/n158/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n159](https://archive.org/details/newspecimenbook00palmrich/page/n159/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n160](https://archive.org/details/newspecimenbook00palmrich/page/n160/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n161](https://archive.org/details/newspecimenbook00palmrich/page/n161/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n162](https://archive.org/details/newspecimenbook00palmrich/page/n162/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n163](https://archive.org/details/newspecimenbook00palmrich/page/n163/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n164](https://archive.org/details/newspecimenbook00palmrich/page/n164/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n251](https://archive.org/details/thirdrevisedspec00palmrich/page/n251/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n252](https://archive.org/details/thirdrevisedspec00palmrich/page/n252/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n253](https://archive.org/details/thirdrevisedspec00palmrich/page/n253/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n254](https://archive.org/details/thirdrevisedspec00palmrich/page/n254/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n255](https://archive.org/details/thirdrevisedspec00palmrich/page/n255/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n257](https://archive.org/details/thirdrevisedspec00palmrich/page/n257/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n258](https://archive.org/details/thirdrevisedspec00palmrich/page/n258/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n260](https://archive.org/details/thirdrevisedspec00palmrich/page/n260/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n261](https://archive.org/details/thirdrevisedspec00palmrich/page/n261/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n263](https://archive.org/details/thirdrevisedspec00palmrich/page/n263/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n264](https://archive.org/details/thirdrevisedspec00palmrich/page/n264/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n265](https://archive.org/details/thirdrevisedspec00palmrich/page/n265/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n266](https://archive.org/details/thirdrevisedspec00palmrich/page/n266/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n267](https://archive.org/details/thirdrevisedspec00palmrich/page/n267/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n268](https://archive.org/details/thirdrevisedspec00palmrich/page/n268/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n269](https://archive.org/details/thirdrevisedspec00palmrich/page/n269/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n272](https://archive.org/details/thirdrevisedspec00palmrich/page/n272/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n274](https://archive.org/details/thirdrevisedspec00palmrich/page/n274/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build palmer-rey-wood-type-borders-1884
python scripts/fontrevival.py sizecheck palmer-rey-wood-type-borders-1884
python scripts/fontrevival.py check palmer-rey-wood-type-borders-1884
python scripts/fontrevival.py glyph palmer-rey-wood-type-borders-1884 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
