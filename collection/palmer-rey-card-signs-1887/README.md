# Palmer and Rey Card Signs 1887

Three broad suit signs for large cards in the San Francisco specimen.

![Historical scan beside the vector revival](specimens/preview.png)

**3 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/PalmerandReyCardSigns1887-Regular.otf) · [TTF](fonts/PalmerandReyCardSigns1887-Regular.ttf) · [WOFF2](web/PalmerandReyCardSigns1887-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/palmer-rey-card-signs-1887-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/palmer-rey-card-signs-1887/svg/palmer-rey-1887-n226-card-sign-6.svg"
     alt="Broad heart with a shallow notch" height="96">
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
    width: 0.832500em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Broad heart with a shallow notch">
  <use href="collection/palmer-rey-card-signs-1887/web/icons.svg#palmer-rey-1887-n226-card-sign-6"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/palmer-rey-card-signs-1887/web/icons.css">
<span class="fr-icon fr-palmer-rey-1887-n226-card-sign-6" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Broad heart with a shallow notch</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
40 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Palmer & Rey

**Designer:** Historical engravers uncredited

**Observed:** A heart, spade and club appear in the row beneath a five of clubs. The spade and club have narrow stems widening to straight feet. The heart has deep shoulders and a short notch. The large club appears five more times on the card.

**Interpreted or new:** Trace the dark silhouettes. Close isolated paper specks inside the solids. Keep the printed curves of the shoulders and the slight differences between lobes. Exclude the frame and numbers.

- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n226](https://archive.org/details/thirdrevisedspec00palmrich/page/n226/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build palmer-rey-card-signs-1887
python scripts/fontrevival.py sizecheck palmer-rey-card-signs-1887
python scripts/fontrevival.py check palmer-rey-card-signs-1887
python scripts/fontrevival.py glyph palmer-rey-card-signs-1887 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
