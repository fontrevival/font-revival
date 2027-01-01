# Cincinnati Hanging Initials 1870

Twelve illustrated capitals on hanging diamonds from Cincinnati’s Ornamented No. 33.

![Historical scan beside the vector revival](specimens/preview.png)

**12 icon(s) · Version 1.002 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/CincinnatiHangingInitials1870-Regular.otf) · [TTF](fonts/CincinnatiHangingInitials1870-Regular.ttf) · [WOFF2](web/CincinnatiHangingInitials1870-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/cincinnati-hanging-initials-1870-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/cincinnati-hanging-initials-1870/svg/cincinnati-1870-p157-diamond-a.svg"
     alt="Letter A on a hanging diamond" height="96">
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
    width: 0.777000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Letter A on a hanging diamond">
  <use href="collection/cincinnati-hanging-initials-1870/web/icons.svg#cincinnati-1870-p157-diamond-a"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/cincinnati-hanging-initials-1870/web/icons.css">
<span class="fr-icon fr-cincinnati-1870-p157-diamond-a" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Letter A on a hanging diamond</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
78 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Cincinnati Type Foundry

**Designer:** Historical engravers uncredited

**Observed:** The 1870 heading MISCELLANEOUSNESS supplies ten letters. The 1882 setting STATE LAWS supplies T and W and repeats A, E, L and S. Palmer & Rey repeat STATE LAWS in 1884 and 1887. The first S from 1884 preserves the fine lines in the shadow, the full diamond and the separate beads.

**Interpreted or new:** The contours follow the printed tiles and beaded chains. Short ruled gaps are joined between measured endpoints. No missing letter has been drawn.

- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 157](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=157) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n68](https://archive.org/details/fifteenthbookofs00cincrich/page/n68/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n84](https://archive.org/details/newspecimenbook00palmrich/page/n84/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n178](https://archive.org/details/thirdrevisedspec00palmrich/page/n178/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build cincinnati-hanging-initials-1870
python scripts/fontrevival.py sizecheck cincinnati-hanging-initials-1870
python scripts/fontrevival.py check cincinnati-hanging-initials-1870
python scripts/fontrevival.py glyph cincinnati-hanging-initials-1870 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
