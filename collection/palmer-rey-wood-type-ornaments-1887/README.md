# Palmer and Rey Wood Type Ornaments 1887

Nine corners, eight dash terminals, thirteen word blocks, three stars, eleven space ornaments and eight pointing hands.

![Historical scan beside the vector revival](specimens/preview.png)

**52 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/PalmerandReyWoodTypeOrnaments1887-Regular.otf) · [TTF](fonts/PalmerandReyWoodTypeOrnaments1887-Regular.ttf) · [WOFF2](web/PalmerandReyWoodTypeOrnaments1887-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/palmer-rey-wood-type-ornaments-1887-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/palmer-rey-wood-type-ornaments-1887/svg/palmer-rey-1887-n266-wood-sc-32.svg"
     alt="Three bolted straps with white stars" height="96">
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
    width: 0.899500em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Three bolted straps with white stars">
  <use href="collection/palmer-rey-wood-type-ornaments-1887/web/icons.svg#palmer-rey-1887-n266-wood-sc-32"></use>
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
<link rel="stylesheet" href="collection/palmer-rey-wood-type-ornaments-1887/web/icons.css">
<span class="fr-icon fr-palmer-rey-1887-n266-wood-sc-32" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Three bolted straps with white stars</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
92 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Palmer & Rey

**Designer:** William H. Page Wood Type Company

**Observed:** Palmer & Rey offered the wood type of the Wm. H. Page Wood Type Co. The six-line corner patterns carry stars along the bands. The eight-line stock has a circular loop, a flower in a square and a diamond in a stepped corner. Each pair of hands has two separately engraved directions. The larger right hand of No. 3 records the same subject as its smaller companion.

**Interpreted or new:** Measure the tilt of adjacent rules or the axes of the individual pieces. Preserve the slope of the rising lettering. Follow the narrow seam where the two cuffs of No. 5 meet. Remove isolated specks and small paper breaks in the solid areas. The small right hand confirms the cuff and fingertips of the nine-line example.

- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n266](https://archive.org/details/thirdrevisedspec00palmrich/page/n266/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n267](https://archive.org/details/thirdrevisedspec00palmrich/page/n267/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n271](https://archive.org/details/thirdrevisedspec00palmrich/page/n271/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n272](https://archive.org/details/thirdrevisedspec00palmrich/page/n272/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n273](https://archive.org/details/thirdrevisedspec00palmrich/page/n273/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n274](https://archive.org/details/thirdrevisedspec00palmrich/page/n274/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build palmer-rey-wood-type-ornaments-1887
python scripts/fontrevival.py sizecheck palmer-rey-wood-type-ornaments-1887
python scripts/fontrevival.py check palmer-rey-wood-type-ornaments-1887
python scripts/fontrevival.py glyph palmer-rey-wood-type-ornaments-1887 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
