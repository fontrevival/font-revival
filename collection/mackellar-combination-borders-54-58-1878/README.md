# MacKellar Combination Borders 54-58 1878

The individually numbered Minionette rail, foliate and engraved spindle components from the original Combination Borders 54 through 58.

![Historical scan beside the vector revival](specimens/preview.png)

**70 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarCombinationBorders54to581878-Regular.otf) · [TTF](fonts/MacKellarCombinationBorders54to581878-Regular.ttf) · [WOFF2](web/MacKellarCombinationBorders54to581878-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-combination-borders-54-58-1878-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/mackellar-combination-borders-54-58-1878/svg/mackellar-1878-border-54-no-1.svg"
     alt="Short tapered stem with a hanging pointed leaf" height="96">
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
    width: 0.769531em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Short tapered stem with a hanging pointed leaf">
  <use href="collection/mackellar-combination-borders-54-58-1878/web/icons.svg#mackellar-1878-border-54-no-1"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/mackellar-combination-borders-54-58-1878/web/icons.css">
<span class="fr-icon fr-mackellar-1878-border-54-no-1" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Short tapered stem with a hanging pointed leaf</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E001 and is recommended from
40 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Designer:** Original engravers uncredited

**Observed:** Both original editions preserve these stock charts on pp. 634–636. Series 55 was sold as a subset of Series 54 and is accounted for by its independently numbered components.

**Interpreted or new:** The clearest native outlines preserve the engraved detail. The inventory cross-references related dimensions, reflections and prior stock.

- [MacKellar, Smiths & Jordan, 1878, p. 634, numbered combination borders.](https://archive.org/details/eleventhbookofsp00mack/page/n575/mode/1up) — United States original published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, 1885, p. 634, numbered combination borders.](https://archive.org/details/cu31924032183760/page/n725/mode/1up) — United States original published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, 1878, p. 635, numbered combination borders.](https://archive.org/details/eleventhbookofsp00mack/page/n577/mode/1up) — United States original published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, 1885, p. 635, numbered combination borders.](https://archive.org/details/cu31924032183760/page/n727/mode/1up) — United States original published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, 1878, p. 636, numbered combination borders.](https://archive.org/details/eleventhbookofsp00mack/page/n579/mode/1up) — United States original published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, 1885, p. 636, numbered combination borders.](https://archive.org/details/cu31924032183760/page/n729/mode/1up) — United States original published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 183](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=183) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n104](https://archive.org/details/fifteenthbookofs00cincrich/page/n104/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-combination-borders-54-58-1878
python scripts/fontrevival.py sizecheck mackellar-combination-borders-54-58-1878
python scripts/fontrevival.py check mackellar-combination-borders-54-58-1878
python scripts/fontrevival.py glyph mackellar-combination-borders-54-58-1878 uniE001
```
