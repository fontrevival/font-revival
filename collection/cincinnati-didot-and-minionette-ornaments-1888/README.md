# Cincinnati Didot and Minionette Ornaments 1888

Two ornaments used with Didot type and two pieces of a border with hatched chevrons and eight-ray stars.

![Historical scan beside the vector revival](specimens/preview.png)

**4 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/CincinnatiDidotandMinionetteOrnaments1888-Regular.otf) · [TTF](fonts/CincinnatiDidotandMinionetteOrnaments1888-Regular.ttf) · [WOFF2](web/CincinnatiDidotandMinionetteOrnaments1888-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/cincinnati-didot-and-minionette-ornaments-1888-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/cincinnati-didot-and-minionette-ornaments-1888/svg/cincinnati-1888-p112-didot-cross.svg"
     alt="Four pointed lozenges joined by a narrow cross" height="96">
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
    width: 0.930000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Four pointed lozenges joined by a narrow cross">
  <use href="collection/cincinnati-didot-and-minionette-ornaments-1888/web/icons.svg#cincinnati-1888-p112-didot-cross"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/cincinnati-didot-and-minionette-ornaments-1888/web/icons.css">
<span class="fr-icon fr-cincinnati-1888-p112-didot-cross" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Four pointed lozenges joined by a narrow cross</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
57 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Cincinnati Type Foundry

**Designer:** Historical engravers uncredited

**Observed:** The Didot settings show a four-armed cross and a pair of leaf terminals. The frame around Unsatisfactory Answers to Correspondents uses alternating impressions of a border identified as Three-Line Minionette No. 6 on printed page 131. The same combination surrounds Display on page 151.

**Interpreted or new:** The cross and leaf terminal follow the printed outlines. Local contrast separates the darker rays from the light chevron and the diagonal spray. The two border parts preserve the hatch pattern to the extent visible in the scan.

- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 112, printed page 74.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=112) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 113, printed page 75.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=113) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 158.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=158) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 169, printed page 131.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=169) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 189, printed page 151.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=189) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build cincinnati-didot-and-minionette-ornaments-1888
python scripts/fontrevival.py sizecheck cincinnati-didot-and-minionette-ornaments-1888
python scripts/fontrevival.py check cincinnati-didot-and-minionette-ornaments-1888
python scripts/fontrevival.py glyph cincinnati-didot-and-minionette-ornaments-1888 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
