# MacKellar Script Word Pieces 1878

Commercial abbreviations, a raised ordinal ending and two settings of Bought of in Italian Script and Graphotype.

![Historical scan beside the vector revival](specimens/preview.png)

**11 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarScriptWordPieces1878-Regular.otf) · [TTF](fonts/MacKellarScriptWordPieces1878-Regular.ttf) · [WOFF2](web/MacKellarScriptWordPieces1878-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-script-word-pieces-1878-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/mackellar-script-word-pieces-1878/svg/mackellar-1878-italian-script-dr.svg"
     alt="Italian Script Dr with an open spiral" height="96">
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
    width: 1.420000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Italian Script Dr with an open spiral">
  <use href="collection/mackellar-script-word-pieces-1878/web/icons.svg#mackellar-1878-italian-script-dr"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/mackellar-script-word-pieces-1878/web/icons.css">
<span class="fr-icon fr-mackellar-1878-italian-script-dr" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Italian Script Dr with an open spiral</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
87 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan

**Designer:** Historical engravers uncredited

**Observed:** Page 50 has three settings of the Italian Script business forms. Graphotype on page 52 places the abbreviations on a line below a promissory note. The date at its head has a raised st.

**Interpreted or new:** The thin strokes and joins follow both impressions of the Eleventh Book. The precise weight of worn lines is approximate. The small spaces between the two letters and their marks follow the printed examples.

- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n51, printed page 50](https://archive.org/details/cu31924032183760/page/n51/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n55, printed page 52](https://archive.org/details/cu31924032183760/page/n55/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n37, printed page 34](https://archive.org/details/printershandyboo00mack/page/n37/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n45, printed page 50](https://archive.org/details/eleventhbookofsp00mack/page/n45/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n49, printed page 52](https://archive.org/details/eleventhbookofsp00mack/page/n49/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-script-word-pieces-1878
python scripts/fontrevival.py sizecheck mackellar-script-word-pieces-1878
python scripts/fontrevival.py check mackellar-script-word-pieces-1878
python scripts/fontrevival.py glyph mackellar-script-word-pieces-1878 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
