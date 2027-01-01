# Palmer and Rey Ribbon and Terminals 1887

A stamped date ornament, two pieces of the striped ribbon carrying the words Type Founders and a small divider beneath the Logotypes heading.

![Historical scan beside the vector revival](specimens/preview.png)

**4 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/PalmerandReyRibbonandTerminals1887-Regular.otf) · [TTF](fonts/PalmerandReyRibbonandTerminals1887-Regular.ttf) · [WOFF2](web/PalmerandReyRibbonandTerminals1887-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/palmer-rey-ribbon-and-terminals-1887-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/palmer-rey-ribbon-and-terminals-1887/svg/palmer-rey-1887-n1-date-spray.svg"
     alt="Three-pronged spear between two curved rays" height="96">
```

### Monochrome sprite

Serve the HTML and the sprite from the same website. Set the CSS `color`
property to change the ink. For a local file, use the individual SVG above.

```html
<style>
  .revival-cut {
    display: inline-block;
    font-size: 96px;
    height: 1em;
    width: 1.123000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Three-pronged spear between two curved rays">
  <use href="collection/palmer-rey-ribbon-and-terminals-1887/web/icons.svg#palmer-rey-1887-n1-date-spray"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/palmer-rey-ribbon-and-terminals-1887/web/icons.css">
<span class="fr-icon fr-palmer-rey-1887-n1-date-spray" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Three-pronged spear between two curved rays</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
75 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Palmer & Rey

**Designer:** Historical engravers uncredited

**Observed:** The cover ornament sits on either side of the date. The rolled ends of the ribbon face one another. Between them an unlettered interval survives before the T. A gap separates the central ring of the divider from the two straight rules.

**Interpreted or new:** Invert the light stamping for tracing and retain the wear at the ends of the rays. Follow the join between the rolled end and the striped field. Clip a single interval of the field without the overprinted letters. Adjust the local thresholds where the left edge of the ring and lower arm print faintly. Omit the separate rules to either side of the ring and follow their slope to straighten it.

- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n1](https://archive.org/details/thirdrevisedspec00palmrich/page/n1/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n203](https://archive.org/details/thirdrevisedspec00palmrich/page/n203/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build palmer-rey-ribbon-and-terminals-1887
python scripts/fontrevival.py sizecheck palmer-rey-ribbon-and-terminals-1887
python scripts/fontrevival.py check palmer-rey-ribbon-and-terminals-1887
python scripts/fontrevival.py glyph palmer-rey-ribbon-and-terminals-1887 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
