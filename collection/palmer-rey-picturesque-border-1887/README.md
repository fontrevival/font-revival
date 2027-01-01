# Palmer and Rey Picturesque Border 1887

Shells, flowering arches, toothed panels, animals and small scenes from Picturesque Combination Border No. 24, with two flourished initials from the notices.

![Historical scan beside the vector revival](specimens/preview.png)

**76 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/PalmerandReyPicturesqueBorder1887-Regular.otf) · [TTF](fonts/PalmerandReyPicturesqueBorder1887-Regular.ttf) · [WOFF2](web/PalmerandReyPicturesqueBorder1887-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/palmer-rey-picturesque-border-1887-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/palmer-rey-picturesque-border-1887/svg/palmer-rey-1887-n224-picturesque-21.svg"
     alt="Rayed corner with a dotted triangle at each end" height="96">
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
    width: 0.907500em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Rayed corner with a dotted triangle at each end">
  <use href="collection/palmer-rey-picturesque-border-1887/web/icons.svg#palmer-rey-1887-n224-picturesque-21"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/palmer-rey-picturesque-border-1887/web/icons.css">
<span class="fr-icon fr-palmer-rey-1887-n224-picturesque-21" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Rayed corner with a dotted triangle at each end</span>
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

**Designer:** Historical engravers uncredited

**Observed:** The first section builds a pediment and columns above two figures on pedestals. The second frames a table of loose sorts with a bird on either side of the heading. The two pages divide 98 numbered characters between them. The notices connect Borders Nos. 25 to 52 with Typographical Ornaments Nos. 53 and 54.

**Interpreted or new:** Level the pieces by the median slope of rows of equal height on each page. Separate dots and fine rays from the dark ground at local contrast. Read the faint outer hairlines separately where they disappear into the paper. Use the impressions of the owl and the seated woman in the first setting for their stronger upper edges. Keep both numbered impressions for comparison. Preserve the original dots and breaks in the shading. The figures, landscapes and animal heads also have three registered ink densities.

- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n224](https://archive.org/details/thirdrevisedspec00palmrich/page/n224/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n225](https://archive.org/details/thirdrevisedspec00palmrich/page/n225/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build palmer-rey-picturesque-border-1887
python scripts/fontrevival.py sizecheck palmer-rey-picturesque-border-1887
python scripts/fontrevival.py check palmer-rey-picturesque-border-1887
python scripts/fontrevival.py glyph palmer-rey-picturesque-border-1887 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
