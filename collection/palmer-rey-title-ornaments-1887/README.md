# Palmer and Rey Title Ornaments 1887

Three individual initials, a hanging divider, a small double flower and a pointing hand from the notices and the Word Ornaments page.

![Historical scan beside the vector revival](specimens/preview.png)

**6 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/PalmerandReyTitleOrnaments1887-Regular.otf) · [TTF](fonts/PalmerandReyTitleOrnaments1887-Regular.ttf) · [WOFF2](web/PalmerandReyTitleOrnaments1887-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/palmer-rey-title-ornaments-1887-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/palmer-rey-title-ornaments-1887/svg/palmer-rey-1887-n13-initial-q.svg"
     alt="Striped initial Q with a spiral in the bowl" height="96">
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
    width: 0.657500em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Striped initial Q with a spiral in the bowl">
  <use href="collection/palmer-rey-title-ornaments-1887/web/icons.svg#palmer-rey-1887-n13-initial-q"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/palmer-rey-title-ornaments-1887/web/icons.css">
<span class="fr-icon fr-palmer-rey-1887-n13-initial-q" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Striped initial Q with a spiral in the bowl</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
114 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Palmer & Rey

**Designer:** Historical engravers uncredited

**Observed:** The Q opens Quotations and the I opens In presenting. A flourished W begins Word Ornaments on page 178. These isolated letters have no complete matching alphabet here.

**Interpreted or new:** Separate the flourished W from the fine rules, leaves and adjacent letter. Exclude loose specks around the I and isolated marks outside the Q. Local ink thresholds retain thin loops, hatching and the white spaces around the fingers. Leave the faint interruption near the end of the right pendant stroke as printed.

- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n13](https://archive.org/details/thirdrevisedspec00palmrich/page/n13/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n15](https://archive.org/details/thirdrevisedspec00palmrich/page/n15/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n188](https://archive.org/details/thirdrevisedspec00palmrich/page/n188/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build palmer-rey-title-ornaments-1887
python scripts/fontrevival.py sizecheck palmer-rey-title-ornaments-1887
python scripts/fontrevival.py check palmer-rey-title-ornaments-1887
python scripts/fontrevival.py glyph palmer-rey-title-ornaments-1887 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
